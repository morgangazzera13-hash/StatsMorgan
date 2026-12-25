import json,cv2,numpy as np,onnxruntime as o,sys,time
det,vid,mod,out=sys.argv[1:5];S=out;d=json.load(open(det));d.setdefault('t',[])
op=o.SessionOptions();op.intra_op_num_threads=1;s=o.InferenceSession(mod,op);nm=s.get_inputs()[0].name;B=s.get_inputs()[0].shape[0];B=B if isinstance(B,int) else 16
V=cv2.VideoCapture(vid);fps=V.get(5)
it=[]  # (temps, clé, n, boîtes)
for k,F in d['r'].items():
    for n,f in enumerate(F):it.append((f['t'],k,n,f['b']))
for i,f in enumerate(d['t']):it.append((f['t'],'T',i,f['b']))
it.sort(key=lambda x:x[0]);pos=-1;fr=None;C=[];K=[];E=[];m=np.array([.485,.456,.406],np.float32);sd=np.array([.229,.224,.225],np.float32);t0=time.time()
def flush(last=False):
    global C
    while len(C)>=B or (last and C):
        x=C[:B];C=C[B:];n=len(x)
        while len(x)<B:x.append(x[0])
        E.append(s.run(None,{nm:np.stack(x)})[0][:n].astype(np.float16))
for t,k,n,b in it:
    i=round(t*fps)
    if i-pos>60 or i<pos:V.set(1,i);pos=i-1
    while pos<i:
        ok=V.grab();pos+=1
        if not ok:break
    ok,g=V.retrieve()
    if not ok:g=fr
    fr=g;z=1280/g.shape[1]
    for j,q in enumerate(b):
        x0,y0,x1,y1=[int(round(v)) for v in(q[0]/z,(q[1]+200)/z,q[2]/z,(q[3]+200)/z)];c=g[max(0,y0):max(y0+2,y1),max(0,x0):max(x0+2,x1)]
        if c.size==0:c=np.zeros((8,4,3),np.uint8)
        c=cv2.resize(c,(128,256),interpolation=cv2.INTER_LINEAR)[:,:,::-1].astype(np.float32)/255;C.append(((c-m)/sd).transpose(2,0,1).astype(np.float32));K.append((k,n,j))
    flush()
flush(True);E=np.concatenate(E);np.savez(out,E=E,K=np.array([f'{a}|{b}|{c}' for a,b,c in K]));print(S,mod,E.shape,round(time.time()-t0))
