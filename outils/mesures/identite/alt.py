# remplace l'identité dans les détections du set pro par une autre projection
import sys,base64;from lda import *
mu,P=proj(list(sys.argv[1]));d=json.load(open('/home/claude/graz/a5det.json'));z=np.load('e5.npz');E=nz(z['E'].astype(np.float32));ix={k:i for i,k in enumerate(z['K'])};F=np.clip(np.round((E-mu)@P.T),-127,127).astype(np.int8)
for k,Fr in d['r'].items():
    for n,f in enumerate(Fr):f['I']={'i8':base64.b64encode(np.stack([F[ix[f'{k}|{n}|{j}']] for j in range(len(f['b']))]).tobytes() if f['b'] else b'').decode()}
json.dump(d,open(sys.argv[2],'w'))
