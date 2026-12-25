import json,sys,numpy as np
v=int(sys.argv[1]);tag=sys.argv[2];pl=[int(x) for x in sys.argv[3].split(',')]
A=[x for x in json.load(open('actions.json')) if x['v']==v];M={'Serv':'Service','Réc':'Réception','Passe':'Relais','Att':'Attaque','Block':'Block','Déf/dépl':'Défense'}
E=json.load(open(f'{tag}_ech.json'));S=E['segs'];print('échanges',len(S),'méthode',E['how'],'images/s',E['bf'],'trous',E['gap'],'arcs',len(E['b']['a']) if E['b'] else None)
B=[x for x in A if x['a'] in('Serv','Réc','Passe','Att','Block')];inn=[x for x in B if any(s-1<=(x['f0']+x['f1'])/50<=e+.5 for s,e,_ in S)];print('actions annotées',len(B),'dans un échange trouvé',len(inn))
out=[(x['a'],x['f0']/25,x['n'],x['opp']) for x in B if x not in inn];print('  dehors',[(a,round(t),n) for a,t,n,o in out][:30])
import os
for n in pl:
    f=f'{tag}_n{n}.json'
    if not os.path.exists(f):continue
    o=json.load(open(f));P=o['tc']['L'];Z=[x for x in A if x['n']==n and x['opp']==1 and x['a'] in M];core=[x for x in Z if x['a']!='Déf/dépl' and x in inn]
    ann=[(x['f0']/25,x['f1']/25) for x in A if x['a']!='Stand'];used=set();ok=g_ok=0;F=[];mis=[]
    def cov(t):return any(a-6<t<b+6 for a,b in ann)
    for p in P:
        c=[x for x in Z if id(x) not in used and x['f0']/25-.6<=p['t']<=x['f1']/25+.6]
        c.sort(key=lambda x:(M[x['a']]!=p['g'],x['a']=='Déf/dépl',abs((x['f0']+x['f1'])/50-p['t'])))
        if c:used.add(id(c[0]));ok+=1;g_ok+=M[c[0]['a']]==p['g'];mis+=[] if M[c[0]['a']]==p['g'] else [(p['t'],p['g'],c[0]['a'])]
        else:F.append((p['t'],p['g'],p['p'],'' if cov(p['t']) else 'hors annotation'))
    fd=[x for x in core if id(x) in used];ms=[(x['a'],round((x['f0']+x['f1'])/50,1)) for x in core if id(x) not in used]
    print(f"\nn°{n} : {len(fd)}/{len(core)} actions trouvées ; {len(P)} propositions, {ok} vraies, {len(F)} fausses ; gestes justes {g_ok}/{ok}; suivi {sum(r['st'] for r in o['p']['r'])}/{len(o['p']['r'])}");print('  ratées',ms);print('  fausses',F);print('  gestes faux',mis)
