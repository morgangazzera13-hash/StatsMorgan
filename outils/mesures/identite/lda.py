import json,numpy as np,scipy.linalg as sl
nz=lambda E:E/(np.linalg.norm(E,axis=1,keepdims=True)+1e-9)
SRC={'1':('/home/claude/ccv/fr.json','e1.npz'),'3':('/home/claude/ccv3/fr3.json','e3.npz'),'E':('ent.json','eE.npz'),'5':('/home/claude/graz/a5det.json','e5.npz')}
_c={}
def pistes(s):
    if s in _c:return _c[s]
    d=json.load(open(SRC[s][0]));z=np.load(SRC[s][1]);E=nz(z['E'].astype(np.float32));ix={k:i for i,k in enumerate(z['K'])};L=[]
    for k,F in d['r'].items():
        act={}
        for n,f in enumerate(F):
            B=np.array(f['b'],float).reshape(-1,4) if len(f['b']) else np.zeros((0,4));new={}
            if n and act and len(B) and f['t']-F[n-1]['t']<.6:
                pn=list(act);A=np.array([F[n-1]['b'][j][:4] for j in pn],float);iw=np.clip(np.minimum(A[:,None,2],B[None,:,2])-np.maximum(A[:,None,0],B[None,:,0]),0,None)*np.clip(np.minimum(A[:,None,3],B[None,:,3])-np.maximum(A[:,None,1],B[None,:,1]),0,None);ar=lambda X:(X[:,2]-X[:,0])*(X[:,3]-X[:,1]);u=iw/(ar(A)[:,None]+ar(B)[None]-iw)
                for a in range(len(pn)):
                    b=int(u[a].argmax());o=np.delete(u[:,b],a)
                    if u[a,b]>.55 and int(u[:,b].argmax())==a and (not len(o) or o.max()<.25):new[b]=act[pn[a]]
            for j in range(len(B)):
                if j not in new:new[j]=[];L.append(new[j])
                new[j].append(ix[f'{k}|{n}|{j}'])
            act=new
    _c[s]=(E,[t for t in L if len(t)>=6]);return _c[s]
def stats(srcs):
    SW=0;BT=[];SB=0;MU=[]
    for s in srcs:   # chaque match compte autant ; écarts entre joueurs mesurés à l'intérieur d'un match
        if s in 'gG':
            z=np.load('g4.npz');E=nz(z['E'].astype(np.float32));K=z['K'];ok=K[:,1]==0 if s=='g' else K[:,1]>=0;ids=np.array([f'{a}_{b}' for a,b,_ in K]);T=[np.where((ids==u)&ok)[0] for u in set(ids[ok])];T=[t for t in T if len(t)>5]
        else:E,T=pistes(s)
        W=0;m=np.array([E[t].mean(0) for t in T])
        for t,c in zip(T,m):x=E[t]-c;W=W+x.T@x/len(x)
        SW=SW+W/len(T);SB=SB+np.cov(m.T);MU.append(m.mean(0))
    return SW/len(srcs),SB/len(srcs),np.mean(MU,0)
def proj(srcs,nd=32,reg=.1):
    Sw,Sb,mu=stats(srcs);Sw=Sw+np.eye(512)*np.trace(Sw)/512*reg;w,V=sl.eigh(Sb,Sw,subset_by_index=[512-nd,511]);P=V.T[::-1]
    F=np.concatenate([(pistes(s)[0][::5]-mu)@P.T for s in srcs if s not in 'gG']);return mu,P/F.std()*8.
if __name__=='__main__':
    for s in ('1','3','E'):print(s,len(pistes(s)[1]))
