import sys,json;sys.path.insert(0,'/home/claude/na')
import os;os.chdir('/home/claude')
from ev import V,S
os.chdir('/home/claude/t39')
T=[(t,'c') for t in V+[939.88,666.43]]+[(t,'s') for t in S]
def ev(L,nm):
    U=set();ok=0;fa=[]
    for x in L:
        c=[i for i,(t,k) in enumerate(T) if i not in U and abs(t-x['t'])<(2.3 if x['g']=='Service' and k=='s' else .4)]
        if c:U.add(min(c,key=lambda i:abs(T[i][0]-x['t'])));ok+=1
        else:fa.append((x['t'],x['g'],x['p']))
    print(nm,'propositions',len(L),'vraies',ok,'/',len(T),'fausses',len(fa),fa,'ratées',[t for i,(t,k) in enumerate(T) if i not in U])
if __name__=='__main__':
    ev(json.load(open('/home/claude/na/tc36.json'))['L'],'v36');o=json.load(open('ent.json'));ev(o['c']['L'],'v39');print(''.join('?' if r.get('k') is None else '165432'[r['k']] for r in o['p']['r']),sum(r['st'] for r in o['p']['r']),len(o['p']['r']))
