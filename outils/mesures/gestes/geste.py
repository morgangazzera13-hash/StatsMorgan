# python3 geste.py <profil> <port> <match> <video> <labels> <sortie> : 1) geste refait sur l'ancienne détection, 2) recherche complète avec la v41
import asyncio,http.server,threading,functools,shutil,json,time,sys,os
from playwright.async_api import async_playwright
PR,PORT,ID,VID,LAB,OUT=sys.argv[1:7];PORT=int(PORT);R='/home/claude/depot/main'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.wasm':'application/wasm'}
s=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
D='/tmp/p42'+os.path.basename(OUT)[:-5];shutil.rmtree(D,ignore_errors=True);shutil.copytree(PR,D,ignore=shutil.ignore_patterns('Cache','Code Cache','Singleton*'))
L={float(k):v for k,v in json.load(open(LAB)).items()};N={'R':'Réception','D':'Défense','P':'Relais','A':'Attaque','B':'Block'}
def ev(nm,P):
    ok=n=0;bad=[]
    for p in P:
        if p['g']=='Service':continue
        g=[v for k,v in L.items() if abs(k-p['t'])<.45]
        if g and g[0] in N:
            n+=1;ok+=N[g[0]]==p['g']
            if N[g[0]]!=p['g']:bad.append((p['t'],N[g[0]],'->',p['g'],p.get('f')))
    print(nm,f'gestes justes {ok}/{n}',bad,flush=True)
async def main():
  async with async_playwright() as p:
    c=await p.chromium.launch_persistent_context(D,viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block',args=['--autoplay-policy=no-user-gesture-required']);q=await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));J=q.evaluate
    await q.goto(f'http://127.0.0.1:{PORT}/index.html');await q.wait_for_timeout(1200);old=await J(f"trGet('c:{ID}')");ev('v40',old['L']);print(old['v'])
    await J("window.__E=[];{const g=geOld;}");await J(f"(()=>{{matchGo({ID});tab(4)}})()");t=time.time()
    while time.time()-t<60 and not await J("!!(tcOn()&&tcOn().v===4)"):await q.wait_for_timeout(200)
    print('repris en',round(time.time()-t,1),'s',await J("tcOn()&&tcOn().v"));m=await J("tcOn().L");ev('repris',m)
    if VID!='-':
        await q.set_input_files('#vfile',VID);await q.wait_for_function('vid.duration>0');await q.wait_for_timeout(2500);await J("(async()=>{await tcOff(VK())})()");t=time.time();await J('void tcScan()');await q.wait_for_timeout(1500)
        while await J('!!TR.on'):await q.wait_for_timeout(3000)
        n=await J("TC.v");json.dump(n,open(OUT,'w'));ev('v41 complète',n['L']);print(round(time.time()-t),'s',[(x['t'],x['g'][:3],x['p']) for x in n['L']],flush=True)
    await c.close()
asyncio.run(main())
